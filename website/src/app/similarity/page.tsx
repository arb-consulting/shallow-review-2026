import { loadFlattenedAgendas, loadSections } from "@/lib/loadData";
import { generateSimilarityGraph } from "@/lib/similarity";
import { Metadata } from "next";
import { APP_SHORT_TITLE } from "@/constants/app";
import SimilarityGraphClient from "./SimilarityGraphClient";

export const metadata: Metadata = {
  title: `Agenda Similarity | ${APP_SHORT_TITLE}`,
  description:
    "Interactive visualization of similarity relationships between AI alignment research agendas",
};

export default function SimilarityPage() {
  const graphData = generateSimilarityGraph(loadFlattenedAgendas(), loadSections());

  return (
    <div className="min-h-screen bg-gray-50">
      <main className="max-w-6xl mx-auto px-4 py-8">
        <h1 className="text-4xl font-bold text-gray-900 mb-2">
          Agenda Similarity Graph
        </h1>
        <p className="text-gray-600 text-lg mb-6">
          Similarity between agendas. Agendas are closer when they link to each other, share
          people, or have the same area, approach or target case.
        </p>
        <p className="text-gray-600 text-lg mb-6">
          Drag nodes, zoom, and pan
          to explore.
        </p>

        {/* Graph component */}
        <SimilarityGraphClient data={graphData} />

        {/* Methodology note */}
        <div className="mt-8 bg-white p-6 rounded-lg shadow-sm">
          <h2 className="text-lg font-semibold text-gray-900 mb-2">
            How Similarity is Calculated
          </h2>
          <p className="text-gray-600 text-sm mb-4">
            Similarity between two agendas is a weighted sum of what they have in common. The
            default weights are:
          </p>
          <ul className="text-sm text-gray-600 space-y-1 list-disc list-inside">
            <li>
              <strong>See also</strong> (40%): either agenda lists the other under &quot;See also&quot;
            </li>
            <li>
              <strong>People</strong> (30%): the share of their listed names that they have in common
            </li>
            <li>
              <strong>Area</strong> (10%): they are in the same area of the taxonomy
            </li>
            <li>
              <strong>Approach</strong> (10%): they have the same general approach
            </li>
            <li>
              <strong>Target case</strong> (10%): they have the same target case
            </li>
          </ul>
          <p className="text-gray-500 text-xs mt-4">
            Use the controls panel to adjust these weights and the similarity
            threshold for edge display. Click on nodes to navigate to their agenda pages.
          </p>
        </div>
      </main>
    </div>
  );
}
