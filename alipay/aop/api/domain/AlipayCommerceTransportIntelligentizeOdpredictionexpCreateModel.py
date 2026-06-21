#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeOdpredictionexpCreateModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    ext_param: Optional[str] = None
    od_prediction_service_task_id: Optional[str] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
