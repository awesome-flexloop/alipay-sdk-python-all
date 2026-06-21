#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentServiceProtocolDTO import RentServiceProtocolDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPathInfoDTO(AlipayModel):
    buyout_path: Optional[str] = None
    detail_path: Optional[str] = None
    protocols: Optional[List[RentServiceProtocolDTO]] = None
    relet_path: Optional[str] = None
    return_path: Optional[str] = None
