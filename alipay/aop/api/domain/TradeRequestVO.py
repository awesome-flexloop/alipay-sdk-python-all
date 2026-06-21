#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeRequestVO(AlipayModel):
    acquirer: Optional[str] = None
    acquirer_mem_id: Optional[str] = None
    aml_status: Optional[str] = None
    biz_ev_code: Optional[str] = None
    biz_pd_code: Optional[str] = None
    client_advice_timestamp: Optional[str] = None
    client_business_id: Optional[str] = None
    client_id: Optional[str] = None
    client_message_id: Optional[str] = None
    client_ref: Optional[str] = None
    client_system: Optional[str] = None
    cnl_ev_code: Optional[str] = None
    cnl_no: Optional[str] = None
    cnl_pd_code: Optional[str] = None
    contra_amount: Optional[str] = None
    contra_ccy: Optional[str] = None
    extension: Optional[str] = None
    inst_entity: Optional[str] = None
    is_locked: Optional[str] = None
    issuer: Optional[str] = None
    issuer_mem_id: Optional[str] = None
    merchant_mcc: Optional[str] = None
    msg_type: Optional[str] = None
    operate_type: Optional[str] = None
    partial_trade: Optional[str] = None
    partner_id: Optional[str] = None
    payment_provider: Optional[str] = None
    payment_type: Optional[str] = None
    product_id: Optional[str] = None
    profile_id: Optional[str] = None
    rate_base_ccy: Optional[str] = None
    rate_ref: Optional[str] = None
    rate_request_mode: Optional[str] = None
    rate_type: Optional[str] = None
    reference_field1: Optional[str] = None
    reference_field2: Optional[str] = None
    reference_field3: Optional[str] = None
    related_message_id: Optional[str] = None
    request_message_id: Optional[str] = None
    requested_rate: Optional[str] = None
    settlement_amount: Optional[str] = None
    settlement_ccy: Optional[str] = None
    side: Optional[str] = None
    slip_point: Optional[str] = None
    time_zone: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    trade_timestamp: Optional[str] = None
    trade_type: Optional[str] = None
    transaction_amount: Optional[str] = None
    transaction_ccy: Optional[str] = None
    transaction_ccy_type: Optional[str] = None
    transaction_type: Optional[str] = None
    user_id: Optional[str] = None
    value_date: Optional[str] = None
