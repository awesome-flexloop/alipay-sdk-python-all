#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OdPredictionLineInfo import OdPredictionLineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeOdpredictionCreateModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    ext_param: Optional[str] = None
    line_list: Optional[List[OdPredictionLineInfo]] = None
    month: Optional[str] = None
    network_version: Optional[str] = None
    od_predict_type: Optional[str] = None
    replace: Optional[str] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
