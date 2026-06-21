#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundItemAOPModel(AlipayModel):
    acctrans_out_biz_no: Optional[str] = None
    amount: Optional[str] = None
    assert_type_code: Optional[str] = None
    bank_card_pay_type: Optional[str] = None
    bank_card_type: Optional[str] = None
    biz_id: Optional[str] = None
    biz_in_no: Optional[str] = None
    biz_out_no: Optional[str] = None
    biz_type: Optional[str] = None
    currency: Optional[str] = None
    dback_amount: Optional[str] = None
    dback_gmt_create: Optional[str] = None
    dback_gmt_est_bk_ack: Optional[str] = None
    dback_gmt_est_bk_into: Optional[str] = None
    dback_inst_account_name: Optional[str] = None
    dback_inst_account_no: Optional[str] = None
    dback_inst_id: Optional[str] = None
    dback_inst_name: Optional[str] = None
    fid: Optional[str] = None
    fund_access_type: Optional[str] = None
    fund_account_no: Optional[str] = None
    fund_biz_type: Optional[str] = None
    fund_create_time: Optional[str] = None
    fund_finish_time: Optional[str] = None
    fund_in_out: Optional[str] = None
    fund_inst_id: Optional[str] = None
    fund_modify_time: Optional[str] = None
    fund_status: Optional[str] = None
    fund_tool_belong_to_crowner: Optional[str] = None
    fund_tool_owner_card_no: Optional[str] = None
    fund_tool_owner_open_id: Optional[str] = None
    fund_tool_type_for_crowner: Optional[str] = None
    fund_tool_type_for_system: Optional[str] = None
    fund_tool_type_name: Optional[str] = None
    gmt_biz_create: Optional[str] = None
    open_self_slip_type: Optional[str] = None
    opposite_biz_card_alias: Optional[str] = None
    opposite_biz_card_no: Optional[str] = None
    opposite_biz_open_id: Optional[str] = None
    opposite_fund_card_no: Optional[str] = None
    opposite_fund_open_id: Optional[str] = None
    out_request_no: Optional[str] = None
    owner_card_no: Optional[str] = None
    owner_open_id: Optional[str] = None
    refund_bank_status: Optional[str] = None
    slip_amount: Optional[str] = None
    slip_id: Optional[str] = None
    slip_status: Optional[str] = None
    sub_prepaid_card_type: Optional[str] = None
    uid: Optional[str] = None
