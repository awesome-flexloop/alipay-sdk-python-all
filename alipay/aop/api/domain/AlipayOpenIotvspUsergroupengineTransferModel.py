#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspUsergroupengineTransferModel(AlipayModel):
    biz_id: Optional[str] = None
    elastic_type: Optional[str] = None
    isv_pid: Optional[str] = None
    org_out_id: Optional[str] = None
    vid_list: Optional[str] = None
