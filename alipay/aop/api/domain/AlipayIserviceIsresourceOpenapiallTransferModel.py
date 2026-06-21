#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceOpenapiallTransferModel(AlipayModel):
    action: Optional[str] = None
    params: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    ur_id: Optional[str] = None
