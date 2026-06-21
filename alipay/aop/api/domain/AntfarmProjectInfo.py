#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntfarmProjectTargetInfo import AntfarmProjectTargetInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfarmProjectInfo(AlipayModel):
    project_id: Optional[str] = None
    project_name: Optional[str] = None
    target_list: Optional[List[AntfarmProjectTargetInfo]] = None
