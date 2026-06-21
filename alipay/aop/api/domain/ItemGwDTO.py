#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemContactVo import ItemContactVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemGwDTO(AlipayModel):
    accept_conditions: Optional[str] = None
    category: Optional[str] = None
    checklist: Optional[str] = None
    code: Optional[str] = None
    contact: Optional[List[ItemContactVo]] = None
    district: Optional[str] = None
    implementation_subject: Optional[str] = None
    link: Optional[str] = None
    name: Optional[str] = None
    online_support: Optional[str] = None
    palm_support: Optional[str] = None
    palm_url: Optional[str] = None
    rel_service: Optional[str] = None
    scene: Optional[str] = None
    service_object: Optional[str] = None
    subject_juridical: Optional[str] = None
    subject_nature: Optional[str] = None
    working_schedule: Optional[str] = None
