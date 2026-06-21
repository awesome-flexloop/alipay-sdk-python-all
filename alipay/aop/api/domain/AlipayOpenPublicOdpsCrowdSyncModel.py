#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicOdpsCrowdSyncModel(AlipayModel):
    channel: Optional[str] = None
    crowd_name: Optional[str] = None
    data_partition: Optional[str] = None
    field_name: Optional[str] = None
    group_id: Optional[str] = None
    table_name: Optional[str] = None
    user_type: Optional[str] = None
