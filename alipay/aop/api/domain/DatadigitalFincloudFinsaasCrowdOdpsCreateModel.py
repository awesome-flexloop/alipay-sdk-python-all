#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CrowdBaseInfoDTO import CrowdBaseInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasCrowdOdpsCreateModel(AlipayModel):
    crowd_base_info_dto: Optional[CrowdBaseInfoDTO] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    organization: Optional[str] = None
    tenant_code: Optional[str] = None
