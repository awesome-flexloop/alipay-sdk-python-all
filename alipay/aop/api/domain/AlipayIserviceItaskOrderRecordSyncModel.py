#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HomeApiRequest import HomeApiRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskOrderRecordSyncModel(AlipayModel):
    home_api_request: Optional[HomeApiRequest] = None
