#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdAssignhistoryQueryModel(AlipayModel):
    apply_type: Optional[str] = None
    current: Optional[str] = None
    end_date: Optional[str] = None
    page_size: Optional[str] = None
    scene_code: Optional[str] = None
    start_date: Optional[str] = None
