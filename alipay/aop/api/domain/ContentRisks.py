#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentRiskDetail import ContentRiskDetail
from alipay.aop.api.domain.SubContentRisks import SubContentRisks
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentRisks(AlipayModel):
    can_mark: Optional[str] = None
    file_id: Optional[str] = None
    file_type: Optional[str] = None
    origin_file: Optional[str] = None
    origin_file_id: Optional[str] = None
    origin_name: Optional[str] = None
    parent_file_id: Optional[str] = None
    risks: Optional[List[ContentRiskDetail]] = None
    sub_contents: Optional[List[SubContentRisks]] = None
