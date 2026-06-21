#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResponseObjManjiangTest(AlipayModel):
    repsponse_id_json: Optional[str] = None
