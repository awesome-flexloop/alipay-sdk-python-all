#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudHeyagentCreateModel(AlipayModel):
    acr: Optional[str] = None
    acr_sub_biz_type: Optional[str] = None
    app_name: Optional[str] = None
    application_id: Optional[str] = None
    biz_name: Optional[str] = None
    boot_type: Optional[str] = None
    open_id: Optional[str] = None
    task_time_out_thres: Optional[str] = None
    uid: Optional[str] = None
    utdid: Optional[str] = None
