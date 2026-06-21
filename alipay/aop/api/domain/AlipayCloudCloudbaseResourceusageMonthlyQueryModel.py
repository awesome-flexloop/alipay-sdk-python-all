#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseResourceusageMonthlyQueryModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    end_month: Optional[str] = None
    fee_item_code: Optional[str] = None
    start_month: Optional[str] = None
