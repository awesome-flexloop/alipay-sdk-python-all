#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConvertedEventDetail import ConvertedEventDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConvertedEventGrpDetail(AlipayModel):
    converted_event_detail_list: Optional[List[ConvertedEventDetail]] = None
    converted_event_grp: Optional[str] = None
    converted_event_grp_name: Optional[str] = None
