#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlarmSubscribe import AlarmSubscribe
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseMonitorAlarmsubscribeModifyModel(AlipayModel):
    alarm_subscribes: Optional[List[AlarmSubscribe]] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    rule_id: Optional[str] = None
