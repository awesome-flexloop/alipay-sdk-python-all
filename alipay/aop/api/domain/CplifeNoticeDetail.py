#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CplifeNoticeImg import CplifeNoticeImg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CplifeNoticeDetail(AlipayModel):
    content: Optional[str] = None
    end_time: Optional[str] = None
    image_list: Optional[List[CplifeNoticeImg]] = None
    start_time: Optional[str] = None
    stickied: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
