#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdExportData(AlipayModel):
    biz_date: Optional[str] = None
    biz_msg: Optional[str] = None
    crowd_code: Optional[str] = None
    export_channel_type: Optional[str] = None
    oss_bucket: Optional[str] = None
    oss_path: Optional[str] = None
    uniq_biz_id: Optional[str] = None
    user_count: Optional[str] = None
