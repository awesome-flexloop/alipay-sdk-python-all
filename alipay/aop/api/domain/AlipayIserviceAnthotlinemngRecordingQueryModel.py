#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceAnthotlinemngRecordingQueryModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_sign: Optional[str] = None
    contact_id: Optional[str] = None
    instance_id: Optional[str] = None
