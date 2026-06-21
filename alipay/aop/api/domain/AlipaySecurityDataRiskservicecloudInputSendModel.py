#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DataInputParam import DataInputParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataRiskservicecloudInputSendModel(AlipayModel):
    input_code: Optional[str] = None
    params: Optional[List[DataInputParam]] = None
    request_id: Optional[str] = None
