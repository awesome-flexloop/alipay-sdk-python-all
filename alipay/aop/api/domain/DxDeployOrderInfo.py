#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DxDeployOrderInfo(AlipayModel):
    biz_ns: Optional[str] = None
    deploy_event_type: Optional[str] = None
    deploy_object_type: Optional[str] = None
    deploy_payload: Optional[str] = None
    gmt_biz_create: Optional[str] = None
    group: Optional[str] = None
    pre_record_id: Optional[str] = None
    record_id: Optional[str] = None
    retry: Optional[str] = None
