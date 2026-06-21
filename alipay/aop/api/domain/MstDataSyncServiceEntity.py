#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MstDataSyncServiceEntity(AlipayModel):
    biz_uniq_id: Optional[str] = None
    extend_info: Optional[str] = None
    operate_type: Optional[str] = None
    service_title: Optional[str] = None
    service_url: Optional[str] = None
