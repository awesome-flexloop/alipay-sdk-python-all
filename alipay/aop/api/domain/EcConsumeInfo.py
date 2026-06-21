#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcConsumeInfo(AlipayModel):
    account_id: Optional[str] = None
    agreement_peer_payer_id: Optional[str] = None
    benefit_amount: Optional[str] = None
    biz_out_no: Optional[str] = None
    category_name: Optional[str] = None
    consume_amount: Optional[str] = None
    consume_biz_type: Optional[str] = None
    consume_category: Optional[str] = None
    consume_fee_with_discount: Optional[str] = None
    consume_memo: Optional[str] = None
    consume_title: Optional[str] = None
    consume_type: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_rule_group_id: Optional[str] = None
    expense_scene_code: Optional[str] = None
    expense_type: Optional[str] = None
    expense_type_sub_category: Optional[str] = None
    ext_infos: Optional[str] = None
    fund_biz_type: Optional[str] = None
    gmt_biz_create: Optional[str] = None
    gmt_receive_pay: Optional[str] = None
    invoice_open_mode: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    open_id: Optional[str] = None
    opposite_full_name: Optional[str] = None
    order_complete_label: Optional[str] = None
    order_complete_time: Optional[str] = None
    pay_no: Optional[str] = None
    payer_card_no: Optional[str] = None
    payer_logon_id: Optional[str] = None
    payer_name: Optional[str] = None
    peer_pay_amount: Optional[str] = None
    peer_payer_card_name: Optional[str] = None
    peer_payer_card_no: Optional[str] = None
    peer_refund_amount: Optional[str] = None
    peer_refund_status: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_status: Optional[str] = None
    related_pay_no: Optional[str] = None
    scene_code: Optional[str] = None
    seller_id: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
    summary_apply_id: Optional[str] = None
    user_id: Optional[str] = None
