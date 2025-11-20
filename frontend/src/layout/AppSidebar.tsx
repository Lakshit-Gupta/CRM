/**
 * TEAM MEMBERS SIDEBAR COMPONENT
 * 
 * This component displays a list of team members in the left sidebar.
 * 
 * ============================================================================
 * DATA FORMAT DOCUMENTATION
 * ============================================================================
 * 
 * TEAM MEMBERS (appData.teamMembers)
 * ----------------------------------------------------------------------------
 * Array of team member objects loaded from: src/data/appData.json
 * 
 * Structure:
 * {
 *   "id": string,              // Unique identifier (e.g., "1", "2", "3")
 *   "name": string,            // Full name (e.g., "John Doe")
 *   "role": string,            // Job title (e.g., "Developer", "Designer")
 *   "avatar": string,          // Image path (e.g., "/images/user/user-01.jpg")
 *   "status": string           // Online status: "online" | "busy" | "offline"
 * }
 * 
 * Status Color Mapping:
 * - "online"  → Green dot  (bg-green-500)
 * - "busy"    → Red dot    (bg-red-500)
 * - "offline" → Gray dot   (bg-gray-400)
 * 
 * Example:
 * {
 *   "teamMembers": [
 *     {
 *       "id": "1",
 *       "name": "Musharof",
 *       "role": "Owner",
 *       "avatar": "/images/user/owner.jpg",
 *       "status": "online"
 *     },
 *     {
 *       "id": "2",
 *       "name": "Sarah Williams",
 *       "role": "Frontend Developer",
 *       "avatar": "/images/user/user-04.jpg",
 *       "status": "busy"
 *     }
 *   ]
 * }
 * 
 * ============================================================================
 */

"use client";
import React, { useState } from "react";
import Link from "next/link";
import Image from "next/image";
import { useSidebar } from "../context/SidebarContext";
import { useTeamMembers } from "../context/TeamMembersContext";
import { HorizontaLDots } from "../icons/index";

const AppSidebar: React.FC = () => {
  const { isExpanded, isMobileOpen, isHovered, setIsHovered } = useSidebar();
  const { teamMembers } = useTeamMembers();

  return (
    <aside
      className={`fixed mt-16 flex flex-col lg:mt-0 top-0 px-5 left-0 bg-white dark:bg-gray-900 dark:border-gray-800 text-gray-900 h-screen transition-all duration-300 ease-in-out z-50 border-r border-gray-200 
        ${isExpanded || isMobileOpen
          ? "w-[290px]"
          : isHovered
            ? "w-[290px]"
            : "w-[90px]"
        }
        ${isMobileOpen ? "translate-x-0" : "-translate-x-full"}
        lg:translate-x-0`}
      onMouseEnter={() => !isExpanded && setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
    >
      <div
        className={`py-8 flex  ${!isExpanded && !isHovered ? "lg:justify-center" : "justify-start"
          }`}
      >
        <Link href="/" className="flex items-center">
          {isExpanded || isHovered || isMobileOpen ? (
            <h1 className="text-2xl font-bold bg-gradient-to-r from-brand-500 to-brand-600 bg-clip-text text-transparent">
              Wokify
            </h1>
          ) : (
            <div className="flex items-center justify-center w-10 h-10 rounded-lg bg-gradient-to-br from-brand-500 to-brand-600 text-white font-bold text-xl">
              W
            </div>
          )}
        </Link>
      </div>

      <div className="flex flex-col overflow-y-auto duration-300 ease-linear no-scrollbar">
        <nav className="mb-6">
          <div className="flex flex-col gap-4">
            <div>
              <h2
                className={`mb-4 text-xs uppercase flex leading-[20px] text-gray-400 ${!isExpanded && !isHovered
                  ? "lg:justify-center"
                  : "justify-start"
                  }`}
              >
                {isExpanded || isHovered || isMobileOpen ? (
                  "Team Members"
                ) : (
                  <HorizontaLDots />
                )}
              </h2>

              <ul className="flex flex-col gap-2">
                {teamMembers.map((member) => (
                  <li key={member.id}>
                    <div
                      className={`flex items-center gap-3 p-3 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800 cursor-pointer transition-colors
                        ${!isExpanded && !isHovered ? "justify-center" : ""}`}
                    >
                      <div className="relative shrink-0">
                        <Image
                          src={member.avatar}
                          alt={member.name}
                          width={40}
                          height={40}
                          className="rounded-full object-cover"
                        />
                        <span className={`absolute bottom-0 right-0 w-3 h-3 border-2 border-white dark:border-gray-900 rounded-full ${member.status === 'online' ? 'bg-green-500' :
                          member.status === 'busy' ? 'bg-red-500' : 'bg-gray-400'
                          }`}></span>
                      </div>

                      {(isExpanded || isHovered || isMobileOpen) && (
                        <div className="overflow-hidden">
                          <h3 className="font-medium text-gray-900 dark:text-white truncate">
                            {member.name}
                          </h3>
                          <p className="text-xs text-gray-500 dark:text-gray-400 truncate">
                            {member.role}
                          </p>
                        </div>
                      )}
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </nav>
      </div>
    </aside>
  );
};

export default AppSidebar;
