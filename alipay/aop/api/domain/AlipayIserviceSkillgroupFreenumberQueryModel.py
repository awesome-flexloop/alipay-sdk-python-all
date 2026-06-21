#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceSkillgroupFreenumberQueryModel(AlipayModel):
    instance_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    skill_group_id: Optional[str] = None
    state: Optional[str] = None
