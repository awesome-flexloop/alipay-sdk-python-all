#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmInfo(AlipayModel):
    ad_code: Optional[str] = None
    ad_code_list: Optional[str] = None
    alarm_publish_unit: Optional[str] = None
    content: Optional[str] = None
    end_time: Optional[str] = None
    level: Optional[str] = None
    out_id: Optional[str] = None
    target_url: Optional[str] = None
    time: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
