#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetectServiceEntity import DetectServiceEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppDetectCreateModel(AlipayModel):
    biz_type: Optional[str] = None
    data_from_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    service_list: Optional[List[DetectServiceEntity]] = None
    tinyapp_id: Optional[str] = None
    tinyapp_partner_id: Optional[str] = None
