#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TaskGoodConfig import TaskGoodConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskRuleConfig(AlipayModel):
    good_list: Optional[List[TaskGoodConfig]] = None
    scene_tag_list: Optional[str] = None
