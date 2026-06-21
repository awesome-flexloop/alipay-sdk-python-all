#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParamEntry import ParamEntry
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCommoninsightQueryModel(AlipayModel):
    owner_pid: Optional[str] = None
    param_list: Optional[List[ParamEntry]] = None
    report_date: Optional[str] = None
    scene_code: Optional[str] = None
