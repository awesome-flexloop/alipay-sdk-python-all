#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowSpdbSpecParams import FreightFlowSpdbSpecParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowTradereconApplyModel(AlipayModel):
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    out_request_no: Optional[str] = None
    parent_card_no: Optional[str] = None
    partner_id: Optional[str] = None
    query_date: Optional[str] = None
    query_num: Optional[str] = None
    query_type: Optional[str] = None
    spdb_spec_params: Optional[FreightFlowSpdbSpecParams] = None
    start_num: Optional[str] = None
    sub_card_no: Optional[str] = None
