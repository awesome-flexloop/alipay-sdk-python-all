#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreightFlowSpdbTradeQueryResultDetail(AlipayModel):
    abstract_content: Optional[str] = None
    acct_name: Optional[str] = None
    act_tr_th_dvc_bnk_rpttn: Optional[str] = None
    act_tr_th_dvry_wy_bnk_nm: Optional[str] = None
    act_tr_th_dvsry_wy_acct: Optional[str] = None
    act_tr_th_dvy_wy_ccnt_nm: Optional[str] = None
    act_tran_date: Optional[str] = None
    b_dstn_m: Optional[str] = None
    bids_no: Optional[str] = None
    channel_seq_no: Optional[str] = None
    child_acct_nm: Optional[str] = None
    child_acct_no: Optional[str] = None
    core_date: Optional[str] = None
    debit_flag: Optional[str] = None
    mrch_name: Optional[str] = None
    mrch_no: Optional[str] = None
    occur_time: Optional[str] = None
    post_script: Optional[str] = None
    remark: Optional[str] = None
    rsrv_fld: Optional[str] = None
    settle_acct_no: Optional[str] = None
    sys_acntg_seq_no: Optional[str] = None
    sys_tran_seq_no: Optional[str] = None
    th_dvrsry_acct_bnk_nm: Optional[str] = None
    th_dvrsry_wc_bnk_rpttn: Optional[str] = None
    th_dvrsry_wy_acct_no: Optional[str] = None
    tran_amt: Optional[str] = None
    tran_cnter_nm: Optional[str] = None
    tran_date: Optional[str] = None
    tran_inst_yll: Optional[str] = None
    tran_seq_srl_no: Optional[str] = None
    tran_time: Optional[str] = None
    tran_time_1: Optional[str] = None
    tran_tp: Optional[str] = None
    ylk_tran_seq_no: Optional[str] = None
    zip_code: Optional[str] = None
