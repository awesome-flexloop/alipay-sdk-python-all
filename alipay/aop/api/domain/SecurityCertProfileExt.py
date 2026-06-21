#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenbizmockMapExt import OpenbizmockMapExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SecurityCertProfileExt(AlipayModel):
    biz_type: Optional[str] = None
    cert_id: Optional[str] = None
    cert_storage_key: Optional[str] = None
    cert_unique_id: Optional[str] = None
    gmt_enable: Optional[str] = None
    openbizmock_map_ext: Optional[List[OpenbizmockMapExt]] = None
    partner_id: Optional[str] = None
    sec_id: Optional[str] = None
    valid_end_time: Optional[str] = None
    valid_start_time: Optional[str] = None
