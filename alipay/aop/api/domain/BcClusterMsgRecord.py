#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BcClusterMsgRecord(AlipayModel):
    biz_id: Optional[str] = None
    msg_name: Optional[str] = None
    send_cluster_ids: Optional[str] = None
    send_time: Optional[str] = None
    status: Optional[str] = None
    template_code: Optional[str] = None
