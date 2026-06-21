#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcCertifiedtripQueryModel(AlipayModel):
    auth_agreement_no: Optional[str] = None
    end_time: Optional[str] = None
    out_waybill_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    push_trip: Optional[str] = None
    start_time: Optional[str] = None
