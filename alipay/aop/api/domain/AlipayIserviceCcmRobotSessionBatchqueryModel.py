#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmRobotSessionBatchqueryModel(AlipayModel):
    begin_time: Optional[str] = None
    end_time: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scene_code: Optional[str] = None
    visitor_id: Optional[str] = None
