#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIcontrolNonstandarddataUploadModel(AlipayModel):
    content: Optional[str] = None
    nebula_id: Optional[str] = None
    out_biz_code: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    type: Optional[str] = None
