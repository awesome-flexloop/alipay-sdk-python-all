#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePeriodcardIndirectconfigCreateModel(AlipayModel):
    group_code: Optional[str] = None
    group_zm_service_id: Optional[str] = None
    notify_app_id: Optional[str] = None
    org_pid: Optional[str] = None
    sign_scene: Optional[str] = None
