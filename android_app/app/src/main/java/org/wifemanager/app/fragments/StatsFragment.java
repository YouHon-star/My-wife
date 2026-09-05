package org.wifemanager.app.fragments;

import android.os.Bundle;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;

import org.wifemanager.app.R;
import org.wifemanager.app.model.Wife;
import org.wifemanager.app.manager.WifeManager;

import java.util.List;
import java.util.Map;

/**
 * 数据统计页：年龄统计、喜好偏好、IP 分布。
 */
public class StatsFragment extends Fragment {

    public static StatsFragment newInstance() {
        return new StatsFragment();
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        View view = inflater.inflate(R.layout.fragment_stats, container, false);
        LinearLayout containerLayout = view.findViewById(R.id.stats_container);

        WifeManager mgr = WifeManager.getInstance(requireContext());
        if (mgr.getWifeCount() == 0) {
            TextView tv = new TextView(requireContext());
            tv.setText(R.string.no_data);
            tv.setTextColor(getResources().getColor(R.color.text_dim, null));
            tv.setTextSize(14);
            containerLayout.addView(tv);
            return view;
        }

        // 1. 年龄统计
        float[] ages = mgr.getAgeStats();
        LinearLayout ageCard = newCard();
        ageCard.addView(makeTitle(getString(R.string.age_stats)));
        LinearLayout ageRow = new LinearLayout(requireContext());
        ageRow.setOrientation(LinearLayout.HORIZONTAL);
        addAgeItem(ageRow, getString(R.string.age_min), ages[0] + " 岁");
        addAgeItem(ageRow, getString(R.string.age_max), ages[1] + " 岁");
        addAgeItem(ageRow, getString(R.string.age_avg), String.format(java.util.Locale.US, "%.1f 岁", ages[2]));
        ageCard.addView(ageRow);
        containerLayout.addView(ageCard);

        // 2. 喜好偏好
        Map<String, Integer> loveStats = mgr.getLoveStats();
        if (!loveStats.isEmpty()) {
            LinearLayout loveCard = newCard();
            loveCard.addView(makeTitle(getString(R.string.love_stats)));
            int count = 0;
            for (Map.Entry<String, Integer> e : loveStats.entrySet()) {
                if (count >= 10) break;
                String bar = repeatBar(e.getValue());
                TextView row = new TextView(requireContext());
                row.setText(e.getKey() + "  " + bar + " (" + e.getValue() + ")");
                row.setTextSize(11);
                row.setTextColor(getResources().getColor(R.color.text, null));
                row.setPadding(0, dp(3), 0, dp(3));
                loveCard.addView(row);
                count++;
            }
            containerLayout.addView(loveCard);
        }

        // 3. IP 来源分布
        Map<String, List<Wife>> categories = mgr.getCategories();
        if (!categories.isEmpty()) {
            LinearLayout catCard = newCard();
            catCard.addView(makeTitle(getString(R.string.ip_stats)));
            // 按数量降序
            List<Map.Entry<String, List<Wife>>> entries =
                    new java.util.ArrayList<>(categories.entrySet());
            entries.sort((a, b) -> b.getValue().size() - a.getValue().size());
            for (Map.Entry<String, List<Wife>> e : entries) {
                LinearLayout row = new LinearLayout(requireContext());
                row.setOrientation(LinearLayout.HORIZONTAL);

                TextView ipTv = new TextView(requireContext());
                ipTv.setText(e.getKey());
                ipTv.setTextSize(11);
                ipTv.setTextColor(getResources().getColor(R.color.text, null));
                ipTv.setLayoutParams(new LinearLayout.LayoutParams(0,
                        ViewGroup.LayoutParams.WRAP_CONTENT, 0.3f));
                row.addView(ipTv);

                TextView barTv = new TextView(requireContext());
                barTv.setText(repeatBar(e.getValue().size()));
                barTv.setTextSize(11);
                barTv.setTextColor(getResources().getColor(R.color.accent2, null));
                barTv.setLayoutParams(new LinearLayout.LayoutParams(0,
                        ViewGroup.LayoutParams.WRAP_CONTENT, 0.4f));
                row.addView(barTv);

                TextView countTv = new TextView(requireContext());
                countTv.setText(e.getValue().size() + " 人");
                countTv.setTextSize(11);
                countTv.setTextColor(getResources().getColor(R.color.green, null));
                countTv.setTypeface(android.graphics.Typeface.DEFAULT_BOLD);
                countTv.setGravity(Gravity.END);
                countTv.setLayoutParams(new LinearLayout.LayoutParams(0,
                        ViewGroup.LayoutParams.WRAP_CONTENT, 0.3f));
                row.addView(countTv);

                row.setPadding(0, dp(4), 0, dp(4));
                catCard.addView(row);
            }
            containerLayout.addView(catCard);
        }

        return view;
    }

    private LinearLayout newCard() {
        LinearLayout card = new LinearLayout(requireContext());
        card.setOrientation(LinearLayout.VERTICAL);
        int pad = dp(12);
        card.setPadding(pad, pad, pad, pad);
        card.setBackgroundResource(R.drawable.bg_card);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.setMargins(0, dp(4), 0, dp(4));
        card.setLayoutParams(lp);
        return card;
    }

    private TextView makeTitle(String text) {
        TextView tv = new TextView(requireContext());
        tv.setText(text);
        tv.setTextSize(13);
        tv.setTextColor(getResources().getColor(R.color.accent, null));
        tv.setTypeface(android.graphics.Typeface.DEFAULT_BOLD);
        tv.setPadding(0, 0, 0, dp(6));
        return tv;
    }

    private void addAgeItem(LinearLayout parent, String label, String value) {
        LinearLayout box = new LinearLayout(requireContext());
        box.setOrientation(LinearLayout.VERTICAL);
        box.setGravity(Gravity.CENTER);
        TextView l = new TextView(requireContext());
        l.setText(label);
        l.setTextSize(9);
        l.setTextColor(getResources().getColor(R.color.text_dim, null));
        l.setGravity(Gravity.CENTER);
        TextView v = new TextView(requireContext());
        v.setText(value);
        v.setTextSize(16);
        v.setTextColor(getResources().getColor(R.color.accent2, null));
        v.setTypeface(android.graphics.Typeface.DEFAULT_BOLD);
        v.setGravity(Gravity.CENTER);
        box.addView(l);
        box.addView(v);
        parent.addView(box, new LinearLayout.LayoutParams(0,
                ViewGroup.LayoutParams.WRAP_CONTENT, 1.0f));
    }

    private String repeatBar(int n) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) sb.append("█");
        return sb.toString();
    }

    private int dp(int v) {
        return (int) (getResources().getDisplayMetrics().density * v);
    }
}
