"use client";

import React, { createContext, useState, useContext, ReactNode, useEffect } from "react";
import { teamMembersAPI, TeamMember } from "@/services/api";

type TeamMembersContextType = {
    teamMembers: TeamMember[];
    addTeamMember: (member: Omit<TeamMember, "id">) => Promise<void>;
    updateTeamMember: (id: string, member: Partial<TeamMember>) => Promise<void>;
    removeTeamMember: (id: string) => Promise<void>;
    isLoading: boolean;
    error: string | null;
};

const TeamMembersContext = createContext<TeamMembersContextType | undefined>(
    undefined
);

export const TeamMembersProvider: React.FC<{ children: ReactNode }> = ({
    children,
}) => {
    const [teamMembers, setTeamMembers] = useState<TeamMember[]>([]);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    // Fetch team members from Flask backend on mount
    useEffect(() => {
        const fetchTeamMembers = async () => {
            setIsLoading(true);
            setError(null);
            try {
                const data = await teamMembersAPI.getAll();
                setTeamMembers(data);
            } catch (error) {
                console.error("Error fetching team members:", error);
                setError("Failed to load team members. Please check if the backend is running.");
                // Optionally: Load from local JSON as fallback
                // const appData = await import("@/data/appData.json");
                // setTeamMembers(appData.teamMembers as TeamMember[]);
            } finally {
                setIsLoading(false);
            }
        };

        fetchTeamMembers();
    }, []);

    const addTeamMember = async (member: Omit<TeamMember, "id">) => {
        setIsLoading(true);
        setError(null);
        try {
            const newMember = await teamMembersAPI.create(member);
            setTeamMembers((prev) => [...prev, newMember]);
        } catch (error) {
            console.error("Error adding team member:", error);
            setError("Failed to add team member. Please try again.");
            throw error;
        } finally {
            setIsLoading(false);
        }
    };

    const updateTeamMember = async (id: string, updates: Partial<TeamMember>) => {
        setIsLoading(true);
        setError(null);
        try {
            const updatedMember = await teamMembersAPI.update(id, updates);
            setTeamMembers((prev) =>
                prev.map((member) => (member.id === id ? updatedMember : member))
            );
        } catch (error) {
            console.error("Error updating team member:", error);
            setError("Failed to update team member. Please try again.");
            throw error;
        } finally {
            setIsLoading(false);
        }
    };

    const removeTeamMember = async (id: string) => {
        setIsLoading(true);
        setError(null);
        try {
            await teamMembersAPI.delete(id);
            setTeamMembers((prev) => prev.filter((member) => member.id !== id));
        } catch (error) {
            console.error("Error removing team member:", error);
            setError("Failed to remove team member. Please try again.");
            throw error;
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <TeamMembersContext.Provider
            value={{ teamMembers, addTeamMember, updateTeamMember, removeTeamMember, isLoading, error }}
        >
            {children}
        </TeamMembersContext.Provider>
    );
};

export const useTeamMembers = () => {
    const context = useContext(TeamMembersContext);
    if (context === undefined) {
        throw new Error("useTeamMembers must be used within a TeamMembersProvider");
    }
    return context;
};
