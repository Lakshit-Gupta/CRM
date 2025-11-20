"use client";
import React, { useState } from "react";
import Image from "next/image";

type TeamMember = {
    id: string;
    name: string;
    role: string;
    avatar: string;
    status: "online" | "busy" | "offline";
};

type AddTeamMemberModalProps = {
    isOpen: boolean;
    onClose: () => void;
    onSave: (member: Omit<TeamMember, "id">) => void;
};

export default function AddTeamMemberModal({
    isOpen,
    onClose,
    onSave,
}: AddTeamMemberModalProps) {
    const [formData, setFormData] = useState({
        name: "",
        role: "",
        avatar: "/images/user/user-01.jpg",
        status: "online" as "online" | "busy" | "offline",
    });

    const [errors, setErrors] = useState({
        name: "",
        role: "",
    });

    const avatarOptions = [
        "/images/user/user-01.jpg",
        "/images/user/user-02.jpg",
        "/images/user/user-03.jpg",
        "/images/user/user-04.jpg",
        "/images/user/user-05.jpg",
        "/images/user/user-06.jpg",
        "/images/user/user-07.jpg",
        "/images/user/user-08.jpg",
        "/images/user/user-09.jpg",
        "/images/user/user-10.jpg",
    ];

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();

        // Validation
        const newErrors = {
            name: formData.name.trim() ? "" : "Name is required",
            role: formData.role.trim() ? "" : "Role is required",
        };

        setErrors(newErrors);

        if (!newErrors.name && !newErrors.role) {
            onSave(formData);
            handleClose();
        }
    };

    const handleClose = () => {
        setFormData({
            name: "",
            role: "",
            avatar: "/images/user/user-01.jpg",
            status: "online",
        });
        setErrors({ name: "", role: "" });
        onClose();
    };

    if (!isOpen) return null;

    return (
        <div className="fixed inset-0 z-[99999] flex items-center justify-center">
            {/* Backdrop */}
            <div
                className="absolute inset-0 bg-black/50 backdrop-blur-sm"
                onClick={handleClose}
            ></div>

            {/* Modal */}
            <div className="relative bg-white dark:bg-gray-900 rounded-2xl shadow-2xl w-full max-w-md mx-4 border border-gray-200 dark:border-gray-800">
                {/* Header */}
                <div className="flex items-center justify-between p-6 border-b border-gray-200 dark:border-gray-800">
                    <div className="flex items-center gap-3">
                        <div className="flex items-center justify-center w-10 h-10 rounded-full bg-brand-500/10 dark:bg-brand-500/20">
                            <svg
                                width="20"
                                height="20"
                                viewBox="0 0 20 20"
                                fill="none"
                                xmlns="http://www.w3.org/2000/svg"
                                className="text-brand-500"
                            >
                                <path
                                    d="M10 4.16667V15.8333M4.16667 10H15.8333"
                                    stroke="currentColor"
                                    strokeWidth="2"
                                    strokeLinecap="round"
                                    strokeLinejoin="round"
                                />
                            </svg>
                        </div>
                        <h2 className="text-xl font-semibold text-gray-900 dark:text-white">
                            Add Team Member
                        </h2>
                    </div>
                    <button
                        onClick={handleClose}
                        className="text-gray-400 hover:text-gray-600 dark:hover:text-gray-300 transition-colors"
                    >
                        <svg
                            width="24"
                            height="24"
                            viewBox="0 0 24 24"
                            fill="none"
                            xmlns="http://www.w3.org/2000/svg"
                        >
                            <path
                                d="M18 6L6 18M6 6L18 18"
                                stroke="currentColor"
                                strokeWidth="2"
                                strokeLinecap="round"
                                strokeLinejoin="round"
                            />
                        </svg>
                    </button>
                </div>

                {/* Form */}
                <form onSubmit={handleSubmit} className="p-6 space-y-5">
                    {/* Name Field */}
                    <div>
                        <label
                            htmlFor="name"
                            className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2"
                        >
                            Full Name <span className="text-red-500">*</span>
                        </label>
                        <input
                            type="text"
                            id="name"
                            value={formData.name}
                            onChange={(e) =>
                                setFormData({ ...formData, name: e.target.value })
                            }
                            className={`w-full px-4 py-2.5 rounded-lg border ${errors.name
                                    ? "border-red-500 dark:border-red-500"
                                    : "border-gray-200 dark:border-gray-800"
                                } bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white placeholder:text-gray-400 dark:placeholder:text-gray-500 focus:border-brand-300 dark:focus:border-brand-700 focus:outline-none focus:ring-3 focus:ring-brand-500/10`}
                            placeholder="Enter full name"
                        />
                        {errors.name && (
                            <p className="mt-1 text-xs text-red-500">{errors.name}</p>
                        )}
                    </div>

                    {/* Role Field */}
                    <div>
                        <label
                            htmlFor="role"
                            className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2"
                        >
                            Role / Position <span className="text-red-500">*</span>
                        </label>
                        <input
                            type="text"
                            id="role"
                            value={formData.role}
                            onChange={(e) =>
                                setFormData({ ...formData, role: e.target.value })
                            }
                            className={`w-full px-4 py-2.5 rounded-lg border ${errors.role
                                    ? "border-red-500 dark:border-red-500"
                                    : "border-gray-200 dark:border-gray-800"
                                } bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white placeholder:text-gray-400 dark:placeholder:text-gray-500 focus:border-brand-300 dark:focus:border-brand-700 focus:outline-none focus:ring-3 focus:ring-brand-500/10`}
                            placeholder="e.g., Frontend Developer"
                        />
                        {errors.role && (
                            <p className="mt-1 text-xs text-red-500">{errors.role}</p>
                        )}
                    </div>

                    {/* Avatar Selection */}
                    <div>
                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                            Avatar
                        </label>
                        <div className="grid grid-cols-5 gap-3">
                            {avatarOptions.map((avatar) => (
                                <button
                                    key={avatar}
                                    type="button"
                                    onClick={() => setFormData({ ...formData, avatar })}
                                    className={`relative rounded-full overflow-hidden border-2 transition-all ${formData.avatar === avatar
                                            ? "border-brand-500 ring-3 ring-brand-500/20"
                                            : "border-gray-200 dark:border-gray-700 hover:border-brand-300 dark:hover:border-brand-700"
                                        }`}
                                >
                                    <Image
                                        src={avatar}
                                        alt="Avatar option"
                                        width={48}
                                        height={48}
                                        className="w-full h-full object-cover"
                                    />
                                    {formData.avatar === avatar && (
                                        <div className="absolute inset-0 bg-brand-500/20 flex items-center justify-center">
                                            <svg
                                                width="20"
                                                height="20"
                                                viewBox="0 0 20 20"
                                                fill="none"
                                                xmlns="http://www.w3.org/2000/svg"
                                                className="text-brand-500"
                                            >
                                                <path
                                                    d="M16.6667 5L7.50004 14.1667L3.33337 10"
                                                    stroke="currentColor"
                                                    strokeWidth="2"
                                                    strokeLinecap="round"
                                                    strokeLinejoin="round"
                                                />
                                            </svg>
                                        </div>
                                    )}
                                </button>
                            ))}
                        </div>
                    </div>

                    {/* Status Selection */}
                    <div>
                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                            Status
                        </label>
                        <div className="flex gap-3">
                            <button
                                type="button"
                                onClick={() => setFormData({ ...formData, status: "online" })}
                                className={`flex-1 px-4 py-2.5 rounded-lg border-2 transition-all ${formData.status === "online"
                                        ? "border-green-500 bg-green-50 dark:bg-green-900/20 text-green-700 dark:text-green-400"
                                        : "border-gray-200 dark:border-gray-800 text-gray-700 dark:text-gray-300 hover:border-green-300 dark:hover:border-green-700"
                                    }`}
                            >
                                <div className="flex items-center justify-center gap-2">
                                    <span className="w-2 h-2 rounded-full bg-green-500"></span>
                                    <span className="text-sm font-medium">Online</span>
                                </div>
                            </button>
                            <button
                                type="button"
                                onClick={() => setFormData({ ...formData, status: "busy" })}
                                className={`flex-1 px-4 py-2.5 rounded-lg border-2 transition-all ${formData.status === "busy"
                                        ? "border-red-500 bg-red-50 dark:bg-red-900/20 text-red-700 dark:text-red-400"
                                        : "border-gray-200 dark:border-gray-800 text-gray-700 dark:text-gray-300 hover:border-red-300 dark:hover:border-red-700"
                                    }`}
                            >
                                <div className="flex items-center justify-center gap-2">
                                    <span className="w-2 h-2 rounded-full bg-red-500"></span>
                                    <span className="text-sm font-medium">Busy</span>
                                </div>
                            </button>
                            <button
                                type="button"
                                onClick={() => setFormData({ ...formData, status: "offline" })}
                                className={`flex-1 px-4 py-2.5 rounded-lg border-2 transition-all ${formData.status === "offline"
                                        ? "border-gray-500 bg-gray-50 dark:bg-gray-800 text-gray-700 dark:text-gray-400"
                                        : "border-gray-200 dark:border-gray-800 text-gray-700 dark:text-gray-300 hover:border-gray-400 dark:hover:border-gray-600"
                                    }`}
                            >
                                <div className="flex items-center justify-center gap-2">
                                    <span className="w-2 h-2 rounded-full bg-gray-400"></span>
                                    <span className="text-sm font-medium">Offline</span>
                                </div>
                            </button>
                        </div>
                    </div>

                    {/* Preview */}
                    <div className="p-4 bg-gray-50 dark:bg-gray-800 rounded-lg border border-gray-200 dark:border-gray-700">
                        <p className="text-xs font-medium text-gray-500 dark:text-gray-400 mb-3">
                            Preview
                        </p>
                        <div className="flex items-center gap-3">
                            <div className="relative">
                                <Image
                                    src={formData.avatar}
                                    alt="Preview"
                                    width={40}
                                    height={40}
                                    className="rounded-full"
                                />
                                <span
                                    className={`absolute bottom-0 right-0 w-3 h-3 border-2 border-white dark:border-gray-800 rounded-full ${formData.status === "online"
                                            ? "bg-green-500"
                                            : formData.status === "busy"
                                                ? "bg-red-500"
                                                : "bg-gray-400"
                                        }`}
                                ></span>
                            </div>
                            <div>
                                <h3 className="font-medium text-gray-900 dark:text-white">
                                    {formData.name || "Team Member Name"}
                                </h3>
                                <p className="text-xs text-gray-500 dark:text-gray-400">
                                    {formData.role || "Role / Position"}
                                </p>
                            </div>
                        </div>
                    </div>

                    {/* Actions */}
                    <div className="flex gap-3 pt-2">
                        <button
                            type="button"
                            onClick={handleClose}
                            className="flex-1 px-4 py-2.5 text-sm font-medium text-gray-700 dark:text-gray-300 bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700 rounded-lg transition-colors"
                        >
                            Cancel
                        </button>
                        <button
                            type="submit"
                            className="flex-1 px-4 py-2.5 text-sm font-semibold text-white bg-brand-500 hover:bg-brand-600 rounded-lg transition-colors shadow-lg shadow-brand-500/30 flex items-center justify-center gap-2"
                        >
                            <svg
                                width="16"
                                height="16"
                                viewBox="0 0 16 16"
                                fill="none"
                                xmlns="http://www.w3.org/2000/svg"
                            >
                                <path
                                    d="M13.3333 4L6 11.3333L2.66667 8"
                                    stroke="currentColor"
                                    strokeWidth="2"
                                    strokeLinecap="round"
                                    strokeLinejoin="round"
                                />
                            </svg>
                            Save Team Member
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
}
