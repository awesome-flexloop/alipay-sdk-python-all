#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIEventAcceptance import GFAOpenAPIEventAcceptance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfacceptanceEventAcceptModel(AlipayModel):
    accept_uniq_no: Optional[str] = None
    ar_no: Optional[str] = None
    biz_ev_code: Optional[str] = None
    biz_pd_code: Optional[str] = None
    cnl_ev_code: Optional[str] = None
    cnl_pd_code: Optional[str] = None
    event_acceptance: Optional[GFAOpenAPIEventAcceptance] = None
    open_id: Optional[str] = None
    out_business_no: Optional[str] = None
    principal_id: Optional[str] = None
    product_code: Optional[str] = None
    service_type: Optional[str] = None
    sub_out_business_no: Optional[str] = None
    tnt_inst_id: Optional[str] = None
