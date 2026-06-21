#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaceMachineInfo(AlipayModel):
    camera_drive_ver: Optional[str] = None
    camera_model: Optional[str] = None
    camera_name: Optional[str] = None
    camera_ver: Optional[str] = None
    ext: Optional[str] = None
    machine_code: Optional[str] = None
    machine_model: Optional[str] = None
    machine_ver: Optional[str] = None
