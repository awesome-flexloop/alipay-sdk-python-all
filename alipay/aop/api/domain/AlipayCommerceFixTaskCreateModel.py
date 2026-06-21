#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FixExtData import FixExtData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFixTaskCreateModel(AlipayModel):
    biz_type: Optional[str] = None
    contact: Optional[str] = None
    contact_phone: Optional[str] = None
    description: Optional[str] = None
    extra: Optional[List[FixExtData]] = None
    file_ids: Optional[str] = None
    handler_id: Optional[str] = None
    outer_id: Optional[str] = None
    outer_system: Optional[str] = None
    problem_id: Optional[str] = None
    rule_scene: Optional[str] = None
    source: Optional[str] = None
    task_category: Optional[str] = None
