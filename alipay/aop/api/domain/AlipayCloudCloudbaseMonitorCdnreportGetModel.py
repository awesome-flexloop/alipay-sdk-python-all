#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseMonitorCdnreportGetModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    domain_names: Optional[str] = None
    end_time: Optional[str] = None
    report_type: Optional[str] = None
    start_time: Optional[str] = None
