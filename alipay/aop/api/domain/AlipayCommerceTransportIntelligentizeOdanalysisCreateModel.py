#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OdAnalysisLineInfo import OdAnalysisLineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeOdanalysisCreateModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    ext_param: Optional[str] = None
    line_info_list: Optional[List[OdAnalysisLineInfo]] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
