#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LiveContentRiskInfo import LiveContentRiskInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveContentInfo(AlipayModel):
    biz_content_type: Optional[str] = None
    content_file_type: Optional[str] = None
    content_id: Optional[str] = None
    content_risk_info_list: Optional[List[LiveContentRiskInfo]] = None
    content_url: Optional[str] = None
    mark_lable_name: Optional[str] = None
