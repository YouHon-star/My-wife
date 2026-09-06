package org.wifemanager.app.fragments;

import android.os.Bundle;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Spinner;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

import org.wifemanager.app.R;
import org.wifemanager.app.adapter.WifeAdapter;
import org.wifemanager.app.dialog.AddEditWifeDialog;
import org.wifemanager.app.dialog.WifeDetailDialog;
import org.wifemanager.app.manager.WifeManager;
import org.wifemanager.app.model.Wife;

import java.util.List;

/**
 * 老婆列表页：搜索、排序、增删改收藏
 */
public class WifeListFragment extends Fragment implements WifeAdapter.OnWifeAction {

    private WifeManager mgr;
    private WifeAdapter adapter;
    private EditText etSearch;
    private Spinner spSort;

    public static WifeListFragment newInstance() {
        return new WifeListFragment();
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        mgr = WifeManager.getInstance(requireContext());
        View view = inflater.inflate(R.layout.fragment_wife_list, container, false);

        // 搜索框
        etSearch = view.findViewById(R.id.et_search);
        etSearch.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence s, int a, int b, int c) {}
            @Override public void onTextChanged(CharSequence s, int a, int b, int c) {
                refreshList();
            }
            @Override public void afterTextChanged(Editable s) {}
        });

        // 排序下拉
        spSort = view.findViewById(R.id.sp_sort);
        spSort.setOnItemSelectedListener(new android.widget.AdapterView.OnItemSelectedListener() {
            @Override public void onItemSelected(android.widget.AdapterView<?> parent, View view, int pos, long id) {
                refreshList();
            }
            @Override public void onNothingSelected(android.widget.AdapterView<?> parent) {}
        });

        // 添加按钮
        Button btnAdd = view.findViewById(R.id.btn_add);
        btnAdd.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                AddEditWifeDialog.show(getChildFragmentManager(), null, WifeListFragment.this);
            }
        });

        // 列表
        RecyclerView rv = view.findViewById(R.id.rv_wife_list);
        rv.setLayoutManager(new LinearLayoutManager(getContext()));
        adapter = new WifeAdapter(requireContext(), this);
        rv.setAdapter(adapter);

        refreshList();
        return view;
    }

    private void refreshList() {
        String keyword = etSearch != null ? etSearch.getText().toString() : "";
        List<Wife> list;
        if (!keyword.isEmpty()) {
            list = mgr.searchWives(keyword);
        } else {
            list = mgr.getAllWives();
        }
        // 排序
        if (spSort != null) {
            int pos = spSort.getSelectedItemPosition();
            String key = pos == 1 ? "age" : pos == 2 ? "birthday" : "name";
            list = mgr.sortWives(key);
        }
        adapter.setData(list);
    }

    // ============ OnWifeAction 回调 ============

    @Override
    public void onToggleFavorite(Wife wife) {
        mgr.toggleFavorite(wife.getName());
        refreshList();
    }

    @Override
    public void onEdit(Wife wife) {
        AddEditWifeDialog.show(getChildFragmentManager(), wife, this);
    }

    @Override
    public void onDelete(Wife wife) {
        mgr.deleteWifeByName(wife.getName());
        refreshList();
    }

    @Override
    public void onDetail(Wife wife) {
        WifeDetailDialog dialog = new WifeDetailDialog(wife);
        dialog.show(getChildFragmentManager(), "wife_detail");
    }

    /** 供对话框回调：数据已变更，刷新列表 */
    public void onDataChanged() {
        refreshList();
    }
}
