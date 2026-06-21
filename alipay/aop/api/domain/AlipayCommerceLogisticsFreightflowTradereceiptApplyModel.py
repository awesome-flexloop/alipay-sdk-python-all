#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowSpdbSpecParams import FreightFlowSpdbSpecParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowTradereceiptApplyModel(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    receipt_type: Optional[str] = None
    spdb_spec_params: Optional[FreightFlowSpdbSpecParams] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
