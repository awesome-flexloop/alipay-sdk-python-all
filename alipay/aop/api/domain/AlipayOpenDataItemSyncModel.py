#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenDataItemSyncModel(AlipayModel):
    event_type: Optional[str] = None
    ext_info: Optional[str] = None
    external_id: Optional[str] = None
    gmt_modified: Optional[str] = None
    operate_type: Optional[str] = None
