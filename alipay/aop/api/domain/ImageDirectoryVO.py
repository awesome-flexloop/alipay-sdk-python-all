#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageDirectoryVO(AlipayModel):
    create_time: Optional[str] = None
    image_directory_id: Optional[str] = None
    image_directory_name: Optional[str] = None
    modify_time: Optional[str] = None
    parent_directory_id: Optional[str] = None
