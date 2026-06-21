#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumeRecordAOPModel(AlipayModel):
    access_channel: Optional[str] = None
    additional_status: Optional[str] = None
    biz_actions: Optional[str] = None
    biz_extra_no: Optional[str] = None
    biz_in_no: Optional[str] = None
    biz_memo: Optional[str] = None
    biz_orig: Optional[str] = None
    biz_out_no: Optional[str] = None
    biz_state: Optional[str] = None
    biz_sub_type: Optional[str] = None
    biz_type: Optional[str] = None
    category_id: Optional[str] = None
    consume_fee: Optional[str] = None
    consume_refund_status: Optional[str] = None
    consume_site: Optional[str] = None
    consume_status: Optional[str] = None
    consume_title: Optional[str] = None
    consume_type: Optional[str] = None
    currency: Optional[str] = None
    delete_over_time: Optional[str] = None
    delete_time: Optional[str] = None
    delete_type: Optional[str] = None
    depositback_status: Optional[str] = None
    flag_locked: Optional[str] = None
    flag_refund: Optional[str] = None
    gmt_biz_create: Optional[str] = None
    gmt_biz_modified: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    gmt_receive_pay: Optional[str] = None
    gmt_send_pay: Optional[str] = None
    has_fund_item: Optional[str] = None
    has_new_fund_item: Optional[str] = None
    in_out: Optional[str] = None
    opposite_card_no: Optional[str] = None
    opposite_login_id: Optional[str] = None
    opposite_name: Optional[str] = None
    opposite_nick_name: Optional[str] = None
    opposite_open_id: Optional[str] = None
    orig_consume_title: Optional[str] = None
    owner_card_no: Optional[str] = None
    owner_customer_id: Optional[str] = None
    owner_login_id: Optional[str] = None
    owner_name: Optional[str] = None
    owner_nick: Optional[str] = None
    owner_open_id: Optional[str] = None
    partner_id: Optional[str] = None
    pay_channel: Optional[str] = None
    peerpayer_real_name: Optional[str] = None
    product: Optional[str] = None
    refund_fee: Optional[str] = None
    service_fee: Optional[str] = None
    total_refund_fee: Optional[str] = None
    trade_from: Optional[str] = None
