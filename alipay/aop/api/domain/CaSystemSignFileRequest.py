#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CaSystemSignAreaRequest import CaSystemSignAreaRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSystemSignFileRequest(AlipayModel):
    ca_system_sign_area_request_list: Optional[List[CaSystemSignAreaRequest]] = None
    file_id: Optional[str] = None
