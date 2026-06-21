#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceMindvJobCreateModel(AlipayModel):
    job_domain: Optional[str] = None
    staff_no: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
