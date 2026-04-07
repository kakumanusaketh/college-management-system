import { useState } from "react";
import { Outlet } from "react-router-dom";
import PortalNavbar from "./PortalNavbar";
import PortalSidebar from "./PortalSidebar";

/**
 * Shell: fixed sidebar (drawer on small screens) + sticky header + main outlet.
 */
export default function PortalLayout({ basePath }) {
  const [mobileOpen, setMobileOpen] = useState(false);
  const closeMobile = () => setMobileOpen(false);

  return (
    <div className="min-h-screen bg-slate-100 dark:bg-slate-950">
      <div className="flex min-h-screen">
        <PortalSidebar
          basePath={basePath}
          mobileOpen={mobileOpen}
          onNavigate={closeMobile}
        />

        <div className="flex min-h-screen min-w-0 flex-1 flex-col lg:pl-0">
          <PortalNavbar onMenuClick={() => setMobileOpen(true)} />
          <main className="flex-1 p-4 md:p-6">
            <div className="mx-auto max-w-6xl">
              <Outlet context={{ basePath }} />
            </div>
          </main>
        </div>
      </div>
    </div>
  );
}
