#--------------------             
# Author : Serge Zaugg
# Description : gui elements
#--------------------

import streamlit as st
import plotly.express as px
from streamlit import session_state as ss
import numpy as np
import pandas as pd
from src.utils import update_ss, plot_scenarios, evaluate_scenarios_rfo

# @st.fragment
def select_distr_param():
    with st.expander("Define scenarios", expanded=True):
        CA, CB, CC = st.columns([0.70, 0.30, 0.10])
        with CA:
            # # 
            # c0, c1, c2, c3, c4, c5, c6, = st.columns([1,2,2,2,2,2,2]) 
            # c0.caption("")
            # c0.caption("")
            # c0.caption("Class A")
            # n1 = c1.number_input(label = "N",  min_value=10, max_value=10000,               value=ss['distr']['n1'],      step=100, key = "k001")
            # mu1x = c2.number_input(label = "Mean X", min_value=-10.0, max_value=10.0,       value=ss['distr']['mu1'][0],  step=1.0, key = "k002")
            # mu1y = c3.number_input(label = "Mean Y", min_value=-10.0, max_value=10.0,       value=ss['distr']['mu1'][1],  step=1.0, key = "k003")
            # std1x = c4.number_input(label = "Stdev X", min_value=0.01, max_value=10.0,      value=ss['distr']['std1'][0], step=0.1, key = "k004")
            # std1y = c5.number_input(label = "Stdev Y", min_value=0.01, max_value=10.0,      value=ss['distr']['std1'][1], step=0.1, key = "k005")
            # corr1 = c6.number_input(label = "Correlation", min_value=-1.0, max_value=+1.0,  value=ss['distr']['corr1'],   step=0.05, key = "k006")
            # # 
            # c0, c1, c2, c3, c4, c5, c6, = st.columns([1,2,2,2,2,2,2]) 
            # c0.caption("")
            # c0.caption("")
            # c0.caption("Class B")
            # n2 = c1.number_input(label = "N",  min_value=10, max_value=10000,               value=ss['distr']['n2'],      step=100, key = "k007")
            # mu2x = c2.number_input(label = "Mean X", min_value=-10.0, max_value=10.0,       value=ss['distr']['mu2'][0],  step=1.0, key = "k008")
            # mu2y = c3.number_input(label = "Mean Y", min_value=-10.0, max_value=10.0,       value=ss['distr']['mu2'][1],  step=1.0, key = "k009")
            # std2x = c4.number_input(label = "Stdev X", min_value=0.01, max_value=10.0,      value=ss['distr']['std2'][0], step=0.1, key = "k010")
            # std2y = c5.number_input(label = "Stdev Y", min_value=0.01, max_value=10.0,      value=ss['distr']['std2'][1], step=0.1, key = "k011")
            # corr2 = c6.number_input(label = "Correlation", min_value=-1.0, max_value=+1.0,  value=ss['distr']['corr2'],   step=0.05, key = "k012")

                
            with st.container(key="compact_sliders"):

                col_a, col_b = st.columns(2, gap="large")

                with col_a:
                    st.markdown("**Class A**")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("N")
                    n1 = c1.slider("N", 10, 1000, ss['distr']['n1'], step=100, key="k001", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Mean X")
                    mu1x = c1.slider("Mean X", -10.0, 10.0, ss['distr']['mu1'][0], step=1.0, key="k002", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Mean Y")
                    mu1y = c1.slider("Mean Y", -10.0, 10.0, ss['distr']['mu1'][1], step=1.0, key="k003", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Stdev X")
                    std1x = c1.slider("Stdev X", 0.50, 10.0, ss['distr']['std1'][0], step=0.50, key="k004", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Stdev Y")
                    std1y = c1.slider("Stdev Y", 0.50, 10.0, ss['distr']['std1'][1], step=0.50, key="k005", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Corr.")
                    corr1 = c1.slider("Correlation", -1.0, 1.0, ss['distr']['corr1'], step=0.05, key="k006", label_visibility="collapsed")


                with col_b:
                    st.markdown("**Class B**")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("N")
                    n2 = c1.slider("N", 10, 1000, ss['distr']['n2'], step=100, key="k007", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Mean X")
                    mu2x = c1.slider("Mean X", -10.0, 10.0, ss['distr']['mu2'][0], step=1.0, key="k008", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Mean Y")
                    mu2y = c1.slider("Mean Y", -10.0, 10.0, ss['distr']['mu2'][1], step=1.0, key="k009", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Stdev X")
                    std2x = c1.slider("Stdev X", 0.50, 10.0, ss['distr']['std2'][0], step=0.50, key="k010", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Stdev Y")
                    std2y = c1.slider("Stdev Y", 0.50, 10.0, ss['distr']['std2'][1], step=0.50, key="k011", label_visibility="collapsed")

                    c0, c1 = st.columns([1, 5])
                    c0.caption("Corr.")
                    corr2 = c1.slider("Correlation", -1.0, 1.0, ss['distr']['corr2'], step=0.05, key="k012", label_visibility="collapsed")
                            
                        
            
            
            # ...
            sce_temp = {
                    'n1' : n1, 'mu1' : [mu1x, mu1y] , 'std1' : [std1x, std1y], 'corr1' : corr1,
                    'n2' : n2, 'mu2' : [mu2x, mu2y] , 'std2' : [std2x, std2y], 'corr2' : corr2,
                    }
        
        with CB:
            fig01 = plot_scenarios(scenarios_di = sce_temp, width = 350, height = 270, margin_r=60, margin_t=30, tit_str = "",
                                   colors = [ss["upar"]["col_a"], ss["upar"]["col_b"]])
            st.plotly_chart(fig01, width='content', key='fig01', config={'staticPlot': True})
        with CC:
            # define a name 
            with st.form("f02", border=False, clear_on_submit=True, enter_to_submit=False):
                    distr_name = "Scenario-"
                    st.text("") 
                    st.text("")   
                    submitted_1 = st.form_submit_button("Store scenario", type="secondary", width='content')  
                    if len(distr_name) < 3:
                        st.text("Name must contain at least 3 charters")  
                    else:    
                        if submitted_1:
                            # add a counter in from of sce name 
                            distr_name = distr_name + str(ss['sce_counter']).zfill(3) 
                            ss['sce_counter'] += 1
                            # store scenario parameters 
                            ss['stored_distr_parameters'][distr_name] = sce_temp
                            # delete initial key 
                            ss['stored_distr_parameters'].pop("Please create a scenario", None)
                            ss["upar"]["par02"] = distr_name
                            # store new defaults 
                            ss['distr'] = sce_temp
                            # get numerical index of newly created scenario name - needed to update defaults of st.selectbox()
                            ss['num_index_sce'] = np.where([a==distr_name for a in ss['stored_distr_parameters'].keys()])[0].item()


# @st.fragment
def select_stored_scenario():
    with st.expander("Run simulations", expanded=True):
        CA, CB, CC = st.columns([0.70, 0.30, 0.10])
        with CA:
            coa, cob = st.columns([0.20, 0.65])
            _ = coa.selectbox('Select a scenario', index=ss['num_index_sce'], options = ss['stored_distr_parameters'].keys(), key = "wid02", on_change = update_ss, args=["wid02", "par02"])  

            if not ss["upar"]["par02"] == 'initial': 
                nnoi_ops = 2**np.arange(0,13,1)

                # _ = cob.segmented_control("Nb pure-noise-features", options=nnoi_ops, selection_mode="multi", 
                #                          default = ss["upar"]["par03"],  key="wid03", on_change=update_ss, args=["wid03", "par03"],)
                

                _ = cob.pills("Nb pure-noise-features", options = nnoi_ops,  selection_mode="multi", default = ss["upar"]["par03"], key="wid03",
                         on_change=update_ss, args=["wid03", "par03"])
                

                coa, cob = st.columns([0.50, 0.50])
                _ = coa.select_slider("RFO max features", options=np.arange(1,31,1), value=ss["upar"]["par04"], key="wid04", on_change=update_ss, args=["wid04", "par04"],)
                _ = cob.slider("RFO nb trees", min_value=1, max_value=30, value=ss["upar"]["par05"], step=1, key="wid05", on_change=update_ss, args=["wid05", "par05"],)

                with CC:                        
                    with st.form("f03", border=False, clear_on_submit=True, enter_to_submit=False):
                        # coa, cob = st.columns([0.20, 0.50])
                        # message01 = "New dataset sampled from scenario at each run to create Monte-Carlo replicates of same scenario"
                        submitted3 = st.form_submit_button("Start simulation", type="secondary", width='content') 
                        if submitted3:
                            resu01 = evaluate_scenarios_rfo(sce = ss['stored_distr_parameters'][ss["upar"]["par02"]],   
                                test_prop = ss["upar"] ["test_size_prop"],
                                nb_noisy_features = ss["upar"]["par03"],  
                                rfo_max_features = ss["upar"]["par04"], 
                                ntrees = ss["upar"]["par05"], 
                                )
                            # include some metadata and scenario
                            df = resu01['df_result']
                            df['scenario'] = ss["upar"]["par02"]
                            df['run_id'] = ss['run_nb']
                            ss['run_nb'] += 1
                            ss['resu'].append(df)
      
        with CB:
            if not ss["upar"]["par02"] == 'initial': 
                fig00 = plot_scenarios(scenarios_di = ss['stored_distr_parameters'][ss["upar"]["par02"]], width = 350, height = 270, 
                                       margin_r=60, margin_t=30, 
                                    #    tit_str = ss["upar"]["par02"], 
                                       colors = [ss["upar"]["col_a"], ss["upar"]["col_b"]])
                st.plotly_chart(fig00, width='content', key='fig00')


@st.cache_data
def prepare_results(li):
    """
    li : a list of dataframes 
    """
    df = pd.concat(li)
    df = df.sort_values(by = [ 'rfo_max_features', 'nb_noisy_features', 'scenario', 'run_id'])
    return(df)


@st.cache_data
def make_plot(df, width, height, plotcol_seq02):
    fig03 = px.line(
        data_frame = df,
        x = 'nb_noisy_features',
        y = 'resu_auc',
        color = 'scenario',
        line_group = 'run_id',
        facet_col = 'rfo_max_features',
        facet_row = 'rfo_nb_trees',
        facet_row_spacing = 0.05, 
        facet_col_spacing = 0.10,
        width = width,
        height = height,
        markers = True,
        template = "plotly_dark",
        log_x = True, 
        color_discrete_sequence = plotcol_seq02,
        labels={'nb_noisy_features' : "Nb of pure-noise-features", 
                'resu_auc' : "ROC-AUC",
                'rfo_max_features' : "RFO max features",
                'rfo_nb_trees' : "RFO nb trees",
                }
        )
    _ = fig03.update_layout(paper_bgcolor="#000000")
    _ = fig03.update_layout(yaxis_range=[0.4,1.05])
    _ = fig03.update_xaxes(showline = True, linecolor = 'white', linewidth = 1, mirror = True)
    _ = fig03.update_yaxes(showline = True, linecolor = 'white', linewidth = 1, mirror = True)
    _ = fig03.update_layout(margin=dict(l=60, r=30, t=50, b=50))
    st.plotly_chart(fig03, width='stretch', key='fig03')


@st.cache_data
def display_stored_distributions(dict_of_distr_params, num_cols = 3):
    """
    description : helper function to display plots in a regular grid 
    dict_of_distr_params : dict stored in ss['stored_distr_parameters']
    """
    if not ss["upar"]["par02"] == 'initial':
        with st.expander("Stored scenarios", expanded=True):
        # with st.container(border=True):
            grid = st.columns(num_cols)
            col = 1
            for ii, k in enumerate (dict_of_distr_params.keys()) :   
                fig_temp = plot_scenarios(scenarios_di = dict_of_distr_params[k], width = 350, height = 300, tit_str = k, colors = [ss["upar"]["col_a"], ss["upar"]["col_b"]]) 
                grid[col-1].plotly_chart(fig_temp, width='content')
                col += 1
                col = 0 if col % num_cols == 0 else col

      

