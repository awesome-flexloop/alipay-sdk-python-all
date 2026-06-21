#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MsgApplyKeyword import MsgApplyKeyword
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMessageTemplateApplyModel(AlipayModel):
    keyword_list: Optional[List[MsgApplyKeyword]] = None
    lib_code: Optional[str] = None
    scene_rule: Optional[str] = None
