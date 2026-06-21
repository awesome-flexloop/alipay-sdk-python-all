#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MenuAnalysisData(AlipayModel):
    avg_click_user_cnt: Optional[str] = None
    click_cnt: Optional[str] = None
    click_user_cnt: Optional[str] = None
    date: Optional[str] = None
    menu_type: Optional[str] = None
    name: Optional[str] = None
    sub_name: Optional[str] = None
