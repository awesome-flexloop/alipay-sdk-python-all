#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StageCateInfoVO import StageCateInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StageGroupInfoVO(AlipayModel):
    group_name: Optional[str] = None
    stage_cate_infos: Optional[List[StageCateInfoVO]] = None
