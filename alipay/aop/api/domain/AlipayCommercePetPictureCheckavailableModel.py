#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePetPictureCheckavailableModel(AlipayModel):
    file_id: Optional[str] = None
    image_type: Optional[str] = None
    pet_type: Optional[str] = None
