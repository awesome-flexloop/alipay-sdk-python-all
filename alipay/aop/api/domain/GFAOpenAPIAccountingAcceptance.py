#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIAccountingAcceptance(AlipayModel):
    amount_map: Optional[str] = None
    biz_bill_nos_map: Optional[str] = None
    biz_elements: Optional[str] = None
    biz_ev_code: Optional[str] = None
    biz_pd_code: Optional[str] = None
    cnl_ev_code: Optional[str] = None
    cnl_pd_code: Optional[str] = None
    gmt_service: Optional[str] = None
    high_amount_map: Optional[str] = None
    inst_code: Optional[str] = None
    memo: Optional[str] = None
    out_business_no: Optional[str] = None
    properties: Optional[str] = None
    service_type: Optional[str] = None
    sub_out_business_no: Optional[str] = None
    system_origin: Optional[str] = None
    tnt_inst_id: Optional[str] = None
