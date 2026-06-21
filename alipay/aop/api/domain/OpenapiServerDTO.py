#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecreateStatus import RecreateStatus
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenapiServerDTO(AlipayModel):
    cell: Optional[str] = None
    hostname: Optional[str] = None
    ip: Optional[str] = None
    pod_name: Optional[str] = None
    pod_no: Optional[str] = None
    pod_uuid: Optional[str] = None
    pod_version: Optional[str] = None
    recreate_info: Optional[RecreateStatus] = None
    release_status: Optional[str] = None
    status: Optional[str] = None
    update_time: Optional[str] = None
    upgrade_progress: Optional[str] = None
