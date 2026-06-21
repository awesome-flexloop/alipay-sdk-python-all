#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIBaseAcceptance(AlipayModel):
    acceptance_id: Optional[str] = None
    biz_ev_code: Optional[str] = None
    biz_pd_code: Optional[str] = None
    cnl_ev_code: Optional[str] = None
    cnl_pd_code: Optional[str] = None
    direction: Optional[str] = None
    identity_id: Optional[str] = None
    out_business_no: Optional[str] = None
    principal_id: Optional[str] = None
    properties: Optional[str] = None
    rel_out_business_no: Optional[str] = None
    rel_sub_out_business_no: Optional[str] = None
    service_type: Optional[str] = None
    solution_id: Optional[str] = None
    sub_out_business_no: Optional[str] = None
    system_origin: Optional[str] = None
