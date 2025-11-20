import { NextRequest, NextResponse } from "next/server";
import fs from "fs";
import path from "path";

const DATA_FILE_PATH = path.join(process.cwd(), "src/data/appData.json");

// GET - Fetch all team members
export async function GET() {
    try {
        const fileContents = fs.readFileSync(DATA_FILE_PATH, "utf8");
        const data = JSON.parse(fileContents);
        return NextResponse.json(data.teamMembers);
    } catch (error) {
        console.error("Error reading team members:", error);
        return NextResponse.json(
            { error: "Failed to fetch team members" },
            { status: 500 }
        );
    }
}

// POST - Add a new team member
export async function POST(request: NextRequest) {
    try {
        const newMember = await request.json();

        // Read current data
        const fileContents = fs.readFileSync(DATA_FILE_PATH, "utf8");
        const data = JSON.parse(fileContents);

        // Add new member with generated ID
        const memberWithId = {
            ...newMember,
            id: String(Date.now()),
        };

        data.teamMembers.push(memberWithId);

        // Write back to file
        fs.writeFileSync(DATA_FILE_PATH, JSON.stringify(data, null, 2), "utf8");

        return NextResponse.json(memberWithId, { status: 201 });
    } catch (error) {
        console.error("Error adding team member:", error);
        return NextResponse.json(
            { error: "Failed to add team member" },
            { status: 500 }
        );
    }
}

// PUT - Update a team member
export async function PUT(request: NextRequest) {
    try {
        const { id, ...updates } = await request.json();

        // Read current data
        const fileContents = fs.readFileSync(DATA_FILE_PATH, "utf8");
        const data = JSON.parse(fileContents);

        // Find and update member
        const memberIndex = data.teamMembers.findIndex(
            (member: any) => member.id === id
        );

        if (memberIndex === -1) {
            return NextResponse.json(
                { error: "Team member not found" },
                { status: 404 }
            );
        }

        data.teamMembers[memberIndex] = {
            ...data.teamMembers[memberIndex],
            ...updates,
        };

        // Write back to file
        fs.writeFileSync(DATA_FILE_PATH, JSON.stringify(data, null, 2), "utf8");

        return NextResponse.json(data.teamMembers[memberIndex]);
    } catch (error) {
        console.error("Error updating team member:", error);
        return NextResponse.json(
            { error: "Failed to update team member" },
            { status: 500 }
        );
    }
}

// DELETE - Remove a team member
export async function DELETE(request: NextRequest) {
    try {
        const { searchParams } = new URL(request.url);
        const id = searchParams.get("id");

        if (!id) {
            return NextResponse.json(
                { error: "Team member ID is required" },
                { status: 400 }
            );
        }

        // Read current data
        const fileContents = fs.readFileSync(DATA_FILE_PATH, "utf8");
        const data = JSON.parse(fileContents);

        // Filter out the member
        const initialLength = data.teamMembers.length;
        data.teamMembers = data.teamMembers.filter(
            (member: any) => member.id !== id
        );

        if (data.teamMembers.length === initialLength) {
            return NextResponse.json(
                { error: "Team member not found" },
                { status: 404 }
            );
        }

        // Write back to file
        fs.writeFileSync(DATA_FILE_PATH, JSON.stringify(data, null, 2), "utf8");

        return NextResponse.json({ success: true, id });
    } catch (error) {
        console.error("Error deleting team member:", error);
        return NextResponse.json(
            { error: "Failed to delete team member" },
            { status: 500 }
        );
    }
}
