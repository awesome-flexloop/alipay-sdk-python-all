#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseMonitorAlarmhistoryQueryModel(AlipayModel):
    alarm_level: Optional[str] = None
    alarm_time: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    desc: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    rule_name: Optional[str] = None
