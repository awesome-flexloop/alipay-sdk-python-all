#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppServiceStatusModifyModel(AlipayModel):
    action: Optional[str] = None
    biz_id: Optional[str] = None
    data_timestamp: Optional[str] = None
    service_spec_code: Optional[str] = None
