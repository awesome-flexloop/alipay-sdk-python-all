#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeSingletripdurationQueryModel(AlipayModel):
    aggregate_type: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    direction: Optional[str] = None
    ext_param: Optional[str] = None
    line_id: Optional[str] = None
    line_key: Optional[str] = None
    request_id: Optional[str] = None
    time_span: Optional[str] = None
